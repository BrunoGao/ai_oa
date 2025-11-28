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
    trigger: 'axis',
    axisPointer: {
      type: 'shadow',
      shadowStyle: {
        color: 'rgba(106, 90, 249, 0.08)'
      }
    },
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
    shadowColor: 'rgba(0, 0, 0, 0.08)'
  },
  grid: {
    left: '5%',
    right: '5%',
    bottom: '5%',
    top: '5%',
    containLabel: true
  },
  xAxis: {
    type: 'category',
    data: ['Frontend', 'Backend', 'DevOps', 'Design', 'QA', 'Product'],
    axisLine: {
      lineStyle: {
        color: '#e5e7eb'
      }
    },
    axisTick: {
      show: false
    },
    axisLabel: {
      color: '#6b7280',
      fontSize: 12,
      fontFamily: 'Inter, sans-serif'
    }
  },
  yAxis: {
    type: 'value',
    axisLine: {
      show: false
    },
    axisTick: {
      show: false
    },
    splitLine: {
      lineStyle: {
        color: 'rgba(0, 0, 0, 0.05)',
        type: 'dashed'
      }
    },
    axisLabel: {
      color: '#9ca3af',
      fontSize: 12,
      fontFamily: 'Inter, sans-serif'
    }
  },
  series: [
    {
      name: 'Team Members',
      type: 'bar',
      data: [12, 15, 8, 6, 10, 7],
      itemStyle: {
        color: {
          type: 'linear',
          x: 0,
          y: 0,
          x2: 0,
          y2: 1,
          colorStops: [
            {
              offset: 0,
              color: '#6A5AF9'
            },
            {
              offset: 1,
              color: '#A78BFA'
            }
          ]
        },
        borderRadius: [10, 10, 0, 0],
        shadowBlur: 8,
        shadowColor: 'rgba(106, 90, 249, 0.3)',
        shadowOffsetY: 4
      },
      barWidth: '45%',
      emphasis: {
        itemStyle: {
          color: {
            type: 'linear',
            x: 0,
            y: 0,
            x2: 0,
            y2: 1,
            colorStops: [
              {
                offset: 0,
                color: '#7B6BFA'
              },
              {
                offset: 1,
                color: '#B99CFB'
              }
            ]
          },
          shadowBlur: 12,
          shadowColor: 'rgba(106, 90, 249, 0.5)'
        }
      }
    }
  ]
}))
</script>
