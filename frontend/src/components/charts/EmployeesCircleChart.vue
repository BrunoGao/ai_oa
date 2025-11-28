<template>
  <BaseChart :option="chartOption" :height="height" />
</template>

<script setup>
import { computed } from 'vue'
import BaseChart from './BaseChart.vue'

const props = defineProps({
  height: {
    type: String,
    default: '320px'
  }
})

const chartOption = computed(() => ({
  tooltip: {
    trigger: 'item',
    backgroundColor: 'rgba(255, 255, 255, 0.95)',
    borderColor: 'rgba(106, 90, 249, 0.2)',
    borderWidth: 1,
    textStyle: {
      color: '#374151',
      fontSize: 13
    },
    padding: 12,
    borderRadius: 8,
    shadowBlur: 10,
    shadowColor: 'rgba(0, 0, 0, 0.08)',
    formatter: '{b}: {c} ({d}%)'
  },
  legend: {
    bottom: '5%',
    left: 'center',
    textStyle: {
      color: '#6b7280',
      fontSize: 12,
      fontFamily: 'Inter, sans-serif'
    },
    itemWidth: 12,
    itemHeight: 12,
    icon: 'circle'
  },
  series: [
    {
      name: 'Employees by Role',
      type: 'pie',
      radius: ['45%', '75%'],
      center: ['50%', '45%'],
      avoidLabelOverlap: false,
      itemStyle: {
        borderRadius: 8,
        borderColor: '#fff',
        borderWidth: 3,
        shadowBlur: 8,
        shadowOffsetY: 2
      },
      label: {
        show: false,
        position: 'center'
      },
      emphasis: {
        scale: true,
        scaleSize: 8,
        label: {
          show: true,
          fontSize: 22,
          fontWeight: 'bold',
          color: '#1f2937',
          fontFamily: 'Poppins, Inter, sans-serif',
          formatter: '{b}\n{c}'
        },
        itemStyle: {
          shadowBlur: 15,
          shadowColor: 'rgba(0, 0, 0, 0.15)'
        }
      },
      labelLine: {
        show: false
      },
      data: [
        {
          value: 25,
          name: 'Engineers',
          itemStyle: {
            color: '#6A5AF9',
            shadowColor: 'rgba(106, 90, 249, 0.3)'
          }
        },
        {
          value: 12,
          name: 'Designers',
          itemStyle: {
            color: '#F97316',
            shadowColor: 'rgba(249, 115, 22, 0.3)'
          }
        },
        {
          value: 18,
          name: 'Product',
          itemStyle: {
            color: '#22C55E',
            shadowColor: 'rgba(34, 197, 94, 0.3)'
          }
        },
        {
          value: 10,
          name: 'QA',
          itemStyle: {
            color: '#A78BFA',
            shadowColor: 'rgba(167, 139, 250, 0.3)'
          }
        },
        {
          value: 8,
          name: 'DevOps',
          itemStyle: {
            color: '#EC4899',
            shadowColor: 'rgba(236, 72, 153, 0.3)'
          }
        }
      ]
    }
  ]
}))
</script>
