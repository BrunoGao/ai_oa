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
    backgroundColor: 'rgba(15, 23, 42, 0.95)',
    borderColor: 'rgba(139, 92, 246, 0.3)',
    borderWidth: 1,
    textStyle: {
      color: '#e5e7eb',
      fontSize: 13
    },
    padding: 12,
    borderRadius: 8,
    shadowBlur: 10,
    shadowColor: 'rgba(0, 0, 0, 0.3)',
    formatter: '<strong>{b}</strong><br/>{c} members ({d}%)'
  },
  legend: {
    bottom: '3%',
    left: 'center',
    textStyle: {
      color: 'rgba(255, 255, 255, 0.6)',
      fontSize: 11,
      fontFamily: 'Inter, sans-serif'
    },
    itemWidth: 10,
    itemHeight: 10,
    icon: 'circle',
    itemGap: 12
  },
  series: [
    {
      name: 'Role Distribution',
      type: 'pie',
      radius: ['40%', '70%'],
      center: ['50%', '42%'],
      avoidLabelOverlap: false,
      itemStyle: {
        borderRadius: 6,
        borderColor: 'rgba(15, 23, 42, 0.8)',
        borderWidth: 2,
        shadowBlur: 12,
        shadowOffsetY: 3
      },
      label: {
        show: true,
        position: 'outside',
        color: 'rgba(255, 255, 255, 0.7)',
        fontSize: 11,
        fontWeight: 'bold',
        fontFamily: 'JetBrains Mono, monospace',
        formatter: '{d}%',
        distanceToLabelLine: 5
      },
      labelLine: {
        show: true,
        length: 8,
        length2: 8,
        lineStyle: {
          color: 'rgba(255, 255, 255, 0.2)',
          width: 1
        }
      },
      emphasis: {
        scale: true,
        scaleSize: 10,
        label: {
          show: true,
          fontSize: 20,
          fontWeight: 'bold',
          color: '#fff',
          fontFamily: 'Poppins, Inter, sans-serif',
          formatter: '{b}\n{c}'
        },
        itemStyle: {
          shadowBlur: 20,
          shadowColor: 'rgba(139, 92, 246, 0.6)'
        }
      },
      data: [
        {
          value: 28,
          name: 'Engineers',
          itemStyle: {
            color: { type: 'linear', x: 0, y: 0, x2: 1, y2: 1, colorStops: [{ offset: 0, color: '#8b5cf6' }, { offset: 1, color: '#7c3aed' }] },
            shadowColor: 'rgba(139, 92, 246, 0.5)'
          }
        },
        {
          value: 15,
          name: 'Designers',
          itemStyle: {
            color: { type: 'linear', x: 0, y: 0, x2: 1, y2: 1, colorStops: [{ offset: 0, color: '#f59e0b' }, { offset: 1, color: '#d97706' }] },
            shadowColor: 'rgba(245, 158, 11, 0.5)'
          }
        },
        {
          value: 18,
          name: 'Product',
          itemStyle: {
            color: { type: 'linear', x: 0, y: 0, x2: 1, y2: 1, colorStops: [{ offset: 0, color: '#10b981' }, { offset: 1, color: '#059669' }] },
            shadowColor: 'rgba(16, 185, 129, 0.5)'
          }
        },
        {
          value: 12,
          name: 'QA',
          itemStyle: {
            color: { type: 'linear', x: 0, y: 0, x2: 1, y2: 1, colorStops: [{ offset: 0, color: '#06b6d4' }, { offset: 1, color: '#0891b2' }] },
            shadowColor: 'rgba(6, 182, 212, 0.5)'
          }
        },
        {
          value: 10,
          name: 'DevOps',
          itemStyle: {
            color: { type: 'linear', x: 0, y: 0, x2: 1, y2: 1, colorStops: [{ offset: 0, color: '#ec4899' }, { offset: 1, color: '#db2777' }] },
            shadowColor: 'rgba(236, 72, 153, 0.5)'
          }
        }
      ]
    }
  ]
}))
</script>
